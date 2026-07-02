
# category_loader.py
# Central place to store all inventory categories.

class CategoryLoader:

    @staticmethod
    def get_categories():
        return {
            "CCTV": {
                "DVR": [
                    "4CH",
                    "8CH",
                    "16CH",
                    "32CH"
                ],
                "Solar Cameras": [
                    "V380Pro Dual",
                    "Hikvision Dual",
                    "IMOU Dual"
                ],
                "4G Rotations": [
                    "V380 Single Lens",
                    "V380 Dual Lens",
                    "Triple View V380",
                    "Triple Rotate V380",
                    "Hikvision Single Lens",
                    "Hikvision Dual Lens"
                ],
                "WiFi Cameras": [
                    "V380 Triple Lens",
                    "V380 Dual Lens WiFi",
                    "ICSEE Dual Lens",
                    "ICSEE Single Lens",
                    "Bulb IMOU",
                    "Bulb V380"
                ],
                "DVR Colour Cameras": [
                    "Hikvision 20M",
                    "Hikvision 40M",
                    "Other 20M",
                    "Other 40M"
                ],
                "DVR IR Cameras": [
                    "20M",
                    "40M"
                ]
            },

            "Cables": {
                "HDMI":["1.5m","3m","5m","10m","15m","20m"],
                "VGA":["1.5m","3m","5m","10m","15m","20m"],
                "USB":["1.5m","3m","5m","10m","15m","20m"],
                "CAT6":["Indoor","PVC Outdoor","Hikvision"],
                "Network Cable":["1.5m","3m","5m","10m","15m","20m"],
                "TT Cable":["Kelaniya","TT + Video Twin"]
            },

            "Power Supply":{
                "Types":["CCTV","DVR","Center Pack"]
            },

            "Hard Disk":{
                "Capacity":["500GB","1TB","2TB","4TB"]
            },

            "SD Cards":{
                "Kingston":["32GB","64GB","128GB"],
                "Hiksemi":["32GB","64GB","128GB"]
            },

            "Accessories":{
                "Items":[
                    "BNC Connector",
                    "Video Balun",
                    "DC Jack",
                    "Cabin Box",
                    "Sun Box"
                ]
            },

            "Networking":{
                "Devices":[
                    "Dialog",
                    "SLT",
                    "Switch",
                    "Old Router"
                ]
            },

            "Monitor":{
                "Size":[
                    "19 Inch",
                    "22 Inch",
                    "24 Inch",
                    "32 Inch"
                ]
            }
        }


if __name__ == "__main__":
    data = CategoryLoader.get_categories()
    for category in data:
        print(category)
