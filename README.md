# sunrise-sunset-calcs
Code for calculating sunrise &amp; sunset timings across various cities &amp; dates

I get the date (YYYY-MM-DD) format from the user & the city

Based on this, the code calculates the co-ordinates, timezone (including DST Offset if reqd) and returns the cosine of the hour angle

From this, we calculate back the sunrise & sunset timings local to UTC which is again converted back to the corresponding timezone of the city

The sunrise & sunset timings along with the daylength are printed

I made use of the geolocator API which extracts the location details (latitude, longitude) from the city which you enter. Just make sure to specify the country also along with the city (like “Cairo, Egypt”). If there are multiple cities with same name, it might return erroneous co-ordinates

Initially, I got the timezone manually from the user. But, I thought “It should be possible to extract the timezone from the co-ordinates?”. A little digging around (thanks to Gemini) helped me achieve the same

Using the TimezoneFinder API, I got the timezone from the latitude & longitude

Based on the date, I also adjusted for the DST (though this I found is not entirely accurate since DST adoption changes between Europe & America)
