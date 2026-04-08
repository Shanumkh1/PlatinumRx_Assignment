minutes = 130

hours = minutes // 60
remaining_minutes = minutes % 60

if hours == 1:
    print(str(hours) + " hr " + str(remaining_minutes) + " minutes")
else:
    print(str(hours) + " hrs " + str(remaining_minutes) + " minutes")