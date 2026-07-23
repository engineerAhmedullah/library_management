from odoo import models, fields, api

class LibraryCategory(models.Model):
    _name = 'library.category'
    _description = 'Book Category'
    _order = 'name'

    name = fields.Char(string='Category Name', required=True)
    code = fields.Char(string='Category Code', required=True)
    description = fields.Text(string='Description')
    default_price = fields.Float(string='Default Price', digits=(12, 2))
    owner_id = fields.Many2one('res.users', string='Category Owner')

    # Inverse One2many from book (already defined in book model as category_id)
    book_ids = fields.One2many('library.book', 'category_id', string='Books in this Category')