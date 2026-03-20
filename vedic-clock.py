import panchanga


class vedic_clock(object):
    
    def __init__(self, location_name, lat, long, timezone):
        self.location_name = location_name
        self.lat = lat
        self.long = long
        self.timezone = timezone
        self.location_obj = panchanga.Place(lat, long, timezone)
        

    def get_panchanga(self, year, month, day):
        # Get the panchang for the given date, time, and location
        julian_date = panchanga.gregorian_to_jd(panchanga.Date(year, month, day))
        print(f"Julian Date: {type(julian_date)}")

        # Extract the relevant information for the vedic clock
        tithi = panchanga.tithi(julian_date, self.location_obj)
        nakshatra = panchanga.nakshatra(julian_date, self.location_obj)
        yoga = panchanga.yoga(julian_date, self.location_obj)
        karana = panchanga.karana(julian_date, self.location_obj)
        vaara = panchanga.vaara(julian_date)
        masa = panchanga.masa(julian_date, self.location_obj)
        raasi = panchanga.raasi(julian_date)
        day_duration = panchanga.day_duration(julian_date, self.location_obj)
        ritu = panchanga.ritu(masa[0])
        sunrise = panchanga.sunrise(julian_date, self.location_obj)
        sunset = panchanga.sunset(julian_date, self.location_obj)
        

        # Create a dictionary to represent the vedic clock
        vedic_clock_data = {
            'tithi': tithi,
            'nakshatra': nakshatra,
            'yoga': yoga,
            'karana': karana,
            'vaara': vaara,
            'masa': masa,
            'raasi': raasi,
            'day_duration': day_duration,
            'ritu': ritu,
            'sunrise': sunrise, 
            'sunset': sunset

        }

        return vedic_clock_data
    
    
if __name__ == "__main__":
    # Example usage
    location_name = "Hapur" #28.737720913887397, 77.78559427583035
    lat = 28.737
    long_ = 77.785
    timezone = +5.5
    
    print(5.5/24)

    clock = vedic_clock(location_name, lat, long_, timezone)
    panchanga_data = clock.get_panchanga(2026, 3, 20)

    print(f"Panchanga for {location_name} on 2026-03-20:")
    print(panchanga_data)