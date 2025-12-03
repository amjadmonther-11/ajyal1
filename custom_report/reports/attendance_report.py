# -*- coding: utf-8 -*-
import logging
_logger = logging.getLogger(__name__)

from odoo import models, api, _
from datetime import timedelta
import time

class StudentAttendanceReport(models.AbstractModel):
    _name = 'report.custom_report.report_student_attendance_template'
    _description = 'Student Attendance Report'


    @api.model
    def _get_report_values(self, docids, data=None):
        if not data.get('date_from') or not data.get('date_to') or not data.get('division_id'):
            raise UserError(_("Please select a valid date range."))
        _logger.info("Data received in report: %s", data)





        from odoo.fields import Date
        date_from = Date.from_string(data['date_from'])
        date_to = Date.from_string(data['date_to'])
        division_id = data['division_id']
        
        # 1. Get all students in the selected division
        division = self.env['education.class.division'].browse(data['division_id'])
        students = division.student_ids.sorted(key=lambda r: r.name)

        _logger.info("Students in division %s: %s", division.name, students)

        
        report_data = []
        
        # 2. Iterate through each student
        for student in students:
            student_data = {
                'student_name': student.name,
                'student_id': student.id, 
                'class_name': division.class_id.name,
                'division_name': division.name,
                'attendance_by_day': {}, # Holds attendance for each day
            }

            print("Data for student:", student_data)

            
            # 3. Iterate through the date range (day by day)
            current_date = date_from
            while current_date <= date_to:
               
                day_of_week = current_date.strftime('%A') 
                
             
                # Find the attendance line for this student on this specific date
                attendance_line = self.env['education.attendance.line'].search([
                    ('student_id', '=', student.id),
                    ('date', '=', current_date),
                    ('division_id', '=', division_id),
                ], limit=1)


           
                
                status = _('N/A') # Not Available (No attendance record found)
                if attendance_line:

                    if attendance_line.state == 'absence':
                        
                            status = _('Absent')

                    elif attendance_line.state == 'attending':
                        status = _('Present')
                
           

                student_data['attendance_by_day'][current_date.strftime('%Y-%m-%d')] = {
                    'day_name': day_of_week,
                    'status': status,
                }
                
                current_date += timedelta(days=1)
            
            report_data.append(student_data)

        # Prepare the list of all dates in the range for the table header
        all_dates = []
        current_date = date_from
        while current_date <= date_to:
            all_dates.append(current_date)
            current_date += timedelta(days=1)

        return {
            'doc_ids': docids,
            'doc_model': 'attendance.report.wizard',
            'data': data,
            'report_data': report_data,
            'all_dates': all_dates,
            'division_name': division.name,
            'class_name': division.class_id.name,
        }

