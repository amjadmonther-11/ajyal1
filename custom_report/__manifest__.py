# -*- coding: utf-8 -*-
{
    "name": "Custom Student Attendance Report",
    "version": "17.0",
    "summary": "Custom wizard and report for student attendance based on education_attendances module.",
    "description": """
        This module provides a custom wizard to select an attendance record and a date range,
        and generates a PDF report showing student attendance status for the five weekdays.
    """,
    "category": "Education",
    "author": "Manus",
    "depends": ['base','education_attendances','education_core'],
    "data": [
        "security/ir.model.access.csv",
        "views/attendance_report_wizard_view.xml",
        "views/menu.xml",
        "reports/attendance_report.xml",
    ],
    "installable": True,
    "auto_install": False,
    "application": False,
}
