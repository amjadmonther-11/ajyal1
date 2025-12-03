# -*- coding: utf-8 -*-
import logging
from odoo import models, fields, api, _
from odoo.exceptions import UserError

class AttendanceReportWizard(models.TransientModel):
    _name = 'attendance.report.wizard'
    _description = 'Wizard for Student Attendance Report'

    attendance_id = fields.Many2one(
        'education.attendance',
        string='Attendance Record',
        required=True,
        help='Select the main attendance record to base the report on.'
    )
    date_from = fields.Date(
        string='Start Date',
        required=True,
        default=fields.Date.today
    )
    date_to = fields.Date(
        string='End Date',
        required=True,
        default=fields.Date.today
    )

    def print_attendance_report(self):
        """
        Action to print the attendance report.
        """
        self.ensure_one()
        
        # Check if the date range is valid
        if self.date_from > self.date_to:
            raise UserError(_('The start date cannot be after the end date.'))

        # Pass the wizard data to the report action
        data = {
            'date_from': self.date_from,
            'date_to': self.date_to,
            'attendance_id': self.attendance_id.id,
            'division_id': self.attendance_id.division_id.id,
            'class_id': self.attendance_id.class_id.id,
        }


        # The report action is defined in reports/attendance_report.xml
        return self.env.ref('custom_report.action_report_student_attendance').report_action(self, data=data)
