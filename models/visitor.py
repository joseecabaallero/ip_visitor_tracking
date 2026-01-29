from odoo import models, fields, api
import requests
from datetime import datetime

class VisitorTracking(models.Model):
    _name = "ip.visitor"
    _description = "Visitor Tracking"

    ip_address = fields.Char(string="IP Address")
    country = fields.Char(string="Country")
    city = fields.Char(string="City")
    latitude = fields.Float(string="Latitude")
    longitude = fields.Float(string="Longitude")
    isp = fields.Char(string="ISP")
    organization = fields.Char(string="Organization")
    visit_time = fields.Datetime(string="Visit Time", default=datetime.now)

    @api.model
    def get_geolocation(self, api_key, ip=None):
        """
        Obtiene la información de geolocalización desde ipgeolocation.io
        """
        url = f"https://api.ipgeolocation.io/ipgeo?apiKey={api_key}"
        if ip:
            url += f"&ip={ip}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            visitor = self.create({
                'ip_address': data.get('ip'),
                'country': data.get('country_name'),
                'city': data.get('city'),
                'latitude': data.get('latitude'),
                'longitude': data.get('longitude'),
                'isp': data.get('isp'),
                'organization': data.get('organization'),
                'visit_time': datetime.now()
            })
            return visitor
        else:
            raise ValueError(f"Error al obtener geolocalización: {response.text}")