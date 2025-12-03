from odoo import fields, models, _

class EducationAttendanceLine(models.Model):
    _inherit = 'education.attendance.line'

    state = fields.Selection([
        ('absence', _('Absence')),  
        ('attending', _('Attending')), 
        ('draft', _('Draft')) 
    ], string=_('Status'), default='attending', required=True)
