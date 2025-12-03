from odoo import fields, models, _

class EducationStudentsAttendance(models.Model):
    _inherit = 'education.attendance'

    def attendance_done(self):
        for records in self.attendance_line:
            

            is_morning_present = records.present_morning
            is_afternoon_present = records.present_afternoon


            is_untouched_present_but_false_booleans = (
                records.state == 'attending' and not is_morning_present and not is_afternoon_present
            )

            if is_untouched_present_but_false_booleans:
                is_morning_present = True
                is_afternoon_present = True

            
            if not is_morning_present and not is_afternoon_present:
                records.full_day_absent = 1
                records.half_day_absent = 0
                records.state = 'absence'
                
            elif not is_morning_present or not is_afternoon_present:
                records.full_day_absent = 0
                records.half_day_absent = 1
                records.state = 'absence'
            
            else:
                records.full_day_absent = 0
                records.half_day_absent = 0
                records.state = 'attending'

        self.state = 'done'