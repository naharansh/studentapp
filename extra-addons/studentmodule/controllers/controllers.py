# from odoo import http


# class Studentmodule(http.Controller):
#     @http.route('/studentmodule/studentmodule', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/studentmodule/studentmodule/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('studentmodule.listing', {
#             'root': '/studentmodule/studentmodule',
#             'objects': http.request.env['studentmodule.studentmodule'].search([]),
#         })

#     @http.route('/studentmodule/studentmodule/objects/<model("studentmodule.studentmodule"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('studentmodule.object', {
#             'object': obj
#         })

