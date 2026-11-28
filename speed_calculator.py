import math
def calculate_distance(lat1,lon1,lat2,lon2):
    lat1=math.radians(lat1)
    lon1=math.radians(lon1)
    lat2=math.radians(lat2)
    lon2=math.radians(lon2)
    difference_lat=lat2-lat1
    difference_long=lon2-lon1
    a=(
        math.sin(difference_lat/2)**2
        +math.cos(lat1)*math.cos(lat2)
        *math.sin(difference_long/2)**2
    )
    a = max(0, min(1, a))
    earth_radius=6371000
    distance=2*earth_radius * math.atan2(
        math.sqrt(a),
        math.sqrt(1-a)
    )
    return distance
def calculate_speed(distance,elapsed_time):
    if elapsed_time <= 0 :
        return 0
    speed=distance/elapsed_time
    speed_km = speed * 3.6
    return speed_km
def calculate_duration(start_clock,stop_clock):
    if start_clock is None or stop_clock is None:
        return 0
    return stop_clock - start_clock 

