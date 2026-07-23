from odoo import models, fields

class LibraryTag(models.Model):
    _name = 'library.tag'
    _description = 'Book Tag'
    _order = 'name'

    name = fields.Char(string='Tag Name', required=True)
    color = fields.Integer(string='Color Index', default=0)
    description = fields.Text(string='Description')

    # Inverse Many2many (optional)
    book_ids = fields.Many2many(
        'library.book',
        relation='book_tag_rel',
        column1='tag_id',
        column2='book_id',
        string='Books'
    )