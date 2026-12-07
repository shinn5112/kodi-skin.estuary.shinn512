"""
Streaming Addon Detector for Kodi Skin
Automatically detects and categorizes streaming addons
"""

import xbmcaddon
import xbmcvfs
import os
import json

class StreamingAddonDetector:
    """Detects installed streaming addons on the system"""
    
    # Known streaming addon IDs
    KNOWN_STREAMING_ADDONS = {
        'plugin.video.crunchyroll': 'Crunchyroll',
        'plugin.video.netflix': 'Netflix',
        'plugin.video.hulu': 'Hulu',
        'plugin.video.hidive': 'HiDive',
        'plugin.video.primevideo': 'Prime Video',
        'plugin.video.disney': 'Disney+',
        'plugin.video.hbomax': 'HBO Max',
        'plugin.video.peacock': 'Peacock',
        'plugin.video.paramount': 'Paramount+',
        'plugin.video.ap.laliga': 'La Liga',
        'plugin.video.streamz': 'Streamz',
        'plugin.video.vimeo': 'Vimeo',
        'plugin.video.youtube': 'YouTube',
        'plugin.video.twitch': 'Twitch',
    }
    
    def __init__(self):
        self.addon = xbmcaddon.Addon()
        self.addons_path = xbmcvfs.translatePath('special://home/addons/')
        
    def get_installed_streaming_addons(self):
        """
        Scan the addons directory and return installed streaming addons
        
        Returns:
            list: List of dicts with addon info (id, name, icon)
        """
        streaming_addons = []
        
        try:
            dirs = os.listdir(self.addons_path)
        except Exception as e:
            print(f"Error reading addons directory: {e}")
            return streaming_addons
        
        for addon_id in dirs:
            addon_path = os.path.join(self.addons_path, addon_id)
            
            # Check if it's a streaming addon
            if addon_id in self.KNOWN_STREAMING_ADDONS:
                addon_info = self._get_addon_info(addon_id, addon_path)
                if addon_info:
                    streaming_addons.append(addon_info)
        
        return streaming_addons
    
    def _get_addon_info(self, addon_id, addon_path):
        """
        Extract addon information from addon.xml
        
        Args:
            addon_id: The addon ID
            addon_path: Full path to the addon
            
        Returns:
            dict: Addon information or None
        """
        addon_xml_path = os.path.join(addon_path, 'addon.xml')
        
        if not os.path.exists(addon_xml_path):
            return None
        
        try:
            addon_obj = xbmcaddon.Addon(addon_id)
            icon = addon_obj.getAddonInfo('icon')
            
            return {
                'id': addon_id,
                'name': self.KNOWN_STREAMING_ADDONS[addon_id],
                'icon': icon,
                'type': 'streaming'
            }
        except Exception as e:
            print(f"Error getting info for {addon_id}: {e}")
            return None
    
    def get_addon_list_as_json(self):
        """Return streaming addons as JSON for skin integration"""
        addons = self.get_installed_streaming_addons()
        return json.dumps(addons, indent=2)


if __name__ == '__main__':
    detector = StreamingAddonDetector()
    addons = detector.get_installed_streaming_addons()
    print(f"Found {len(addons)} streaming addon(s):")
    for addon in addons:
        print(f"  - {addon['name']} ({addon['id']})")
