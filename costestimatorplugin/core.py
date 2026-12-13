"""Estimates the cost of an assembly based upon is parts. Uses price breaks for calculations"""


from plugin import InvenTreePlugin

from plugin.mixins import UrlsMixin, UserInterfaceMixin

from . import PLUGIN_VERSION


class CostEstimatorPlugin(UrlsMixin, UserInterfaceMixin, InvenTreePlugin):

    """CostEstimatorPlugin - custom InvenTree plugin."""

    # Plugin metadata
    TITLE = "CostEstimatorPlugin"
    NAME = "CostEstimatorPlugin"
    SLUG = "costestimatorplugin"
    DESCRIPTION = "Estimates the cost of an assembly based upon is parts. Uses price breaks for calculations"
    VERSION = PLUGIN_VERSION

    # Additional project information
    AUTHOR = "David Wild"
    
    LICENSE = "MIT"

    # Optionally specify supported InvenTree versions
    # MIN_VERSION = '0.18.0'
    # MAX_VERSION = '2.0.0'

    # Render custom UI elements to the plugin settings page
    ADMIN_SOURCE = "Settings.js:RenderPluginSettings"
    
    
    
    
    
    
    
    # Custom URL endpoints (from UrlsMixin)
    # Ref: https://docs.inventree.org/en/latest/plugins/mixins/urls/
    def setup_urls(self):
        """Configure custom URL endpoints for this plugin."""
        from django.urls import path

        from .views import ExampleView

        return [
            # Provide path to a simple custom view - replace this with your own views
            path('example/', ExampleView.as_view(), name='example-view'),
        ]
    

    # User interface elements (from UserInterfaceMixin)
    # Ref: https://docs.inventree.org/en/latest/plugins/mixins/ui/
    
    # Custom UI panels
    def get_ui_panels(self, request, context: dict, **kwargs):
        """Return a list of custom panels to be rendered in the InvenTree user interface."""

        panels = []

        # Only display this panel for the 'part' target
        if context.get('target_model') == 'part':
            panels.append({
                'key': 'costestimatorplugin-panel',
                'title': 'CostEstimatorPlugin',
                'description': 'Custom panel description',
                'icon': 'ti:mood-smile:outline',
                'source': self.plugin_static_file('Panel.js:RenderCostEstimatorPluginPanel'),
                'context': {
                    # Provide additional context data to the panel'foo': 'bar'
                }
            })
        
        return panels
    

    

    
    
