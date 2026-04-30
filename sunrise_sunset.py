import numpy as np
#import pandas as pd
import math
import pytz
from datetime import datetime
import os
import matplotlib.pyplot as plt
from geopy.geocoders import Photon
from timezonefinder import TimezoneFinder

#Calculate the Timezone Offset
def get_utc_offset(lat, lng, date_str):
    # Step 1: Get timezone
    tf = TimezoneFinder()
    timezone_str = tf.timezone_at(lat=lat, lng=lng)

    tz = pytz.timezone(timezone_str)

    # Step 2: Create datetime from user input (no timezone yet)
    dt = datetime.strptime(date_str, "%Y-%m-%d")

    # Step 3: Localize (this applies DST rules correctly)
    localized_dt = tz.localize(dt, is_dst=None)

    # Step 4: Extract UTC offset
    offset = localized_dt.utcoffset().total_seconds() / 3600

    return offset

def full_dark():
  ha = 360
  sunrise = (360-ha)/15
  sunset = ha/15

  UTC_sunrise = 0
  UTC_sunset = 24

  hrs_sunlight = 0

  print("There is no sunrise. 24 hrs darkness")

def full_sun():
  ha = 0
  sunrise = (360-ha)/15
  sunset = ha/15

  UTC_sunrise = 24
  UTC_sunset = 0

  hrs_sunlight = 24

  print("There is sunlight throughout the day. 24 hrs sunlight")

def normal_case(cos_ha, Sun_Decl):
  ha = math.degrees(math.acos(cos_ha))
  sunrise = (360-ha)/15
  sunset = ha/15

  UTC_sunrise = (sunrise + RA - 0.06571*t_rise - 6.622)%24
  UTC_sunset = (sunset + RA - 0.06571*t_set - 6.622)%24

  sunrise_local = (UTC_sunrise-lambda_h+hr_offset)%24
  sunset_local = (UTC_sunset-lambda_h+hr_offset)%24

  sunrise_hr = int(sunrise_local - sunrise_local%1)
  sunrise_mins = int((sunrise_local%1)*60)

  sunset_hr = int(sunset_local - sunset_local%1)
  sunset_mins = int((sunset_local%1)*60)

  hrs_sunlight = (sunset_local-sunrise_local)%24

  print("\nSunrise happens at ",sunrise_hr%12,":","%02d" % (sunrise_mins,),"am")
  print("Sunrise happens at ",sunset_hr%12,":","%02d" % (sunset_mins,),"pm")
  print("\nHours of Sunlight: ",hrs_sunlight)
  print("\nHour Angle: ",ha)
  print("Solar Declination: ",Sun_Decl)
  print("\n")

n = input("Enter date in format YYYY-MM-DD: ")

dt = datetime.strptime(n, "%Y-%m-%d")
day_of_year = dt.timetuple().tm_yday

# Initialize Nominatim API
geolocator = Photon(user_agent="MyApp")

user_input = int(input("\nDo you want to: \n1. Enter City Name\n2. Enter latitude & longitude manually? "))

if user_input == 1:
    city_name = input("\nEnter City: ")

    location = geolocator.geocode(city_name)

    latitude = location.latitude
    longitude = location.longitude

    print("\nThe latitude of the location is: ", location.latitude)
    print("The longitude of the location is: ", location.longitude)
else:
   latitude = float(input("\nEnter latitude(North: +ve & South: -ve): "))
   longitude = float(input("Enter longitude(East: +ve & West: -ve): "))

hr_offset = get_utc_offset(latitude, longitude, n)

#Calculating lambda_h
lambda_h = longitude/15

#Calculating t_rise & t_set
t_rise = day_of_year + (6-lambda_h)/24
t_set = day_of_year + (18-lambda_h)/24

#Sun's Mean Anomaly (M)
M = 0.9856*t_rise - 3.289

#Sun's True Latitude (L)
L = M + 1.916*math.sin(math.radians(M)) + 0.02*math.sin(math.radians(M)) + 282.634
L = L%360

#Right Ascension (RA)
RA = math.degrees(math.atan(0.91764*math.tan(math.radians(L))))

#L_quad & RA_quad
L_quad = L%90
RA_quad = RA%90

#Updated RA
RA = (RA + L_quad - RA_quad)/15

#Sun's Declination
Sun_Decl = math.degrees(math.asin(0.39782*math.sin(math.radians(L))))
#print("Solar Declination: ", Sun_Decl)
#Sun's local hour angle (ha)
cos_ha = (math.cos(math.radians(90.833)) - (math.sin(math.radians(Sun_Decl))*math.sin(math.radians(latitude))))/(math.cos(math.radians(Sun_Decl))*math.cos(math.radians(latitude)))
print("Cosine of Hour Angle: ", cos_ha)
if cos_ha > 1: #24 hrs darkness
    full_dark()
elif cos_ha < -1: #24 hrs sunlight
    full_sun()
else:
    normal_case(cos_ha, Sun_Decl)