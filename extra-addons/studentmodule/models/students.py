from odoo import models,fields

class Courses(models.Model) :
        _name="student.course"
        _description="Course"
        name=fields.Char(string="Course",required=True)
        description=fields.Text(strign="Description")


class Students(models.Model):
            _name="student.student"
            _description="Students"
            name=fields.Char(string="Name",required=True)
            age=fields.Integer(string="age",required=True)
            email=fields.Char(string="email",required=True)
            courses=fields.Many2many("student.course",string='Assigned Courses')