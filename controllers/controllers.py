# -*- coding: utf-8 -*-
# from odoo import http


# class Refugioggj(http.Controller):
#     @http.route('/refugioggj/refugioggj', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/refugioggj/refugioggj/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('refugioggj.listing', {
#             'root': '/refugioggj/refugioggj',
#             'objects': http.request.env['refugioggj.refugioggj'].search([]),
#         })

#     @http.route('/refugioggj/refugioggj/objects/<model("refugioggj.refugioggj"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('refugioggj.object', {
#             'object': obj
#         })

