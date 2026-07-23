from odoo import models, fields, api
import csv
import io
import base64
import logging

_logger = logging.getLogger(__name__)

class LibraryExportMixin(models.AbstractModel):
    """
    Abstract model providing reusable export functionality.
    Any model inheriting this mixin gets an export method.
    """
    _name = 'library.export.mixin'
    _description = 'Export Mixin'

    def action_export_csv(self):
        """
        Export the current recordset to CSV and return as a binary file download.
        """
        self.ensure_one()  # Usually used on a recordset, we'll handle multiple
        # For simplicity, we export all records in the recordset.
        # We'll get field names dynamically.
        model = self.env[self._name]
        # Get fields to export (excluding binary and relational for simplicity)
        fields_to_export = []
        for fname, field in model._fields.items():
            if field.type not in ['binary', 'one2many', 'many2many']:
                fields_to_export.append(fname)

        # Prepare CSV
        output = io.StringIO()
        writer = csv.writer(output)
        # Header
        writer.writerow(fields_to_export)
        # Data rows
        for record in self:
            row = []
            for fname in fields_to_export:
                value = record[fname]
                if isinstance(value, models.Model):
                    value = value.display_name
                row.append(str(value) if value is not None else '')
            writer.writerow(row)

        csv_data = output.getvalue()
        output.close()

        # Create attachment
        attachment = self.env['ir.attachment'].create({
            'name': f'export_{self._name}_{fields.Datetime.now()}.csv',
            'datas': base64.b64encode(csv_data.encode('utf-8')),
            'type': 'binary',
            'mimetype': 'text/csv',
        })

        # Return action to download
        return {
            'type': 'ir.actions.act_url',
            'url': f'/web/content/{attachment.id}?download=true',
            'target': 'self',
        }