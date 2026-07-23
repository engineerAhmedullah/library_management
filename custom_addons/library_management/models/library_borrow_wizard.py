from odoo import models, fields, api, _
from odoo.exceptions import UserError
from datetime import timedelta

class LibraryBorrowWizard(models.TransientModel):
    """
    TransientModel for borrowing a book via a wizard.
    Data is temporary and auto-cleaned.
    """
    _name = 'library.borrow.wizard'
    _description = 'Borrow Book Wizard'

    book_id = fields.Many2one('library.book', string='Book', required=True)
    borrower_name = fields.Char(string='Borrower Name', required=True)
    borrower_phone = fields.Char(string='Phone')
    borrow_date = fields.Date(string='Borrow Date', required=True, default=fields.Date.today)
    expected_return_date = fields.Date(string='Expected Return Date', required=True,
                                       default=fields.Date.today() + timedelta(days=14))

    def action_borrow(self):
        """
        Create a borrow record and update book status.
        """
        self.ensure_one()
        if not self.book_id:
            raise UserError(_('Please select a book.'))

        # Check if book is available
        if not self.book_id.is_available or self.book_id.status == 'borrowed':
            raise UserError(_('This book is not available for borrowing.'))

        # Create borrow record
        borrow = self.env['library.borrow'].create({
            'book_id': self.book_id.id,
            'borrower_name': self.borrower_name,
            'borrower_phone': self.borrower_phone,
            'borrow_date': self.borrow_date,
            'expected_return_date': self.expected_return_date,
            'state': 'borrowed',
        })

        # Update book status
        self.book_id.write({
            'is_available': False,
            'status': 'borrowed',
            'last_borrowed': fields.Datetime.now(),
        })

        # Close the wizard
        return {'type': 'ir.actions.act_window_close'}