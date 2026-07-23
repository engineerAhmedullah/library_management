from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
from datetime import timedelta

class LibraryBorrow(models.Model):
    """
    Persistent model to track borrowing transactions.
    Each record represents a borrow event.
    """
    _name = 'library.borrow'
    _description = 'Book Borrow Record'
    _order = 'borrow_date DESC'

    name = fields.Char(string='Reference', required=True, copy=False, default='New')
    book_id = fields.Many2one('library.book', string='Book', required=True, ondelete='cascade')
    borrower_name = fields.Char(string='Borrower Name', required=True)
    borrower_phone = fields.Char(string='Borrower Phone')
    borrow_date = fields.Date(string='Borrow Date', required=True, default=fields.Date.today)
    expected_return_date = fields.Date(string='Expected Return Date', required=True,
                                       default=fields.Date.today() + timedelta(days=14))
    return_date = fields.Date(string='Actual Return Date')
    state = fields.Selection([
        ('borrowed', 'Borrowed'),
        ('returned', 'Returned'),
        ('overdue', 'Overdue'),
    ], string='Status', default='borrowed', required=True)

    # Computed field: days overdue
    days_overdue = fields.Integer(string='Days Overdue', compute='_compute_days_overdue', store=True)

    @api.depends('expected_return_date', 'return_date', 'state')
    def _compute_days_overdue(self):
        for record in self:
            if record.state == 'borrowed' and record.expected_return_date < fields.Date.today():
                delta = fields.Date.today() - record.expected_return_date
                record.days_overdue = delta.days
            else:
                record.days_overdue = 0

    @api.constrains('borrow_date', 'expected_return_date')
    def _check_dates(self):
        for record in self:
            if record.borrow_date and record.expected_return_date and \
               record.expected_return_date < record.borrow_date:
                raise ValidationError(_('Expected return date cannot be before borrow date.'))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'name' not in vals or vals['name'] == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('library.borrow') or 'New'
        return super().create(vals_list)

    def do_return(self):
        """
        Mark the borrow record as returned and update the book status.
        """
        for rec in self:
            rec.write({
                'return_date': fields.Date.today(),
                'state': 'returned',
            })
            # Update book availability
            rec.book_id.write({
                'is_available': True,
                'status': 'available',
            })
        return True