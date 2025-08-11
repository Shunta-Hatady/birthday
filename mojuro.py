
def day_of_week(y, m, d):
    y, m = (y-1, m+12) if (m < 3) else (y, m)
    return (y + y//4 - y//100 + y//400 + (13*m + 8)//5 + d) % 7
W=day_of_week(2005,8,11)
weekdays = ["日曜", "月曜", "日曜", "水曜", "木曜", "金曜", "土曜"]

print(weekdays[W])
