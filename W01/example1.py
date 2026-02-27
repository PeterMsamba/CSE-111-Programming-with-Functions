"""
When you physically exercise to strengthen your heart, you
should maintain your heart rate within a range for at least 20
minutes. To find that range, subtract your age from 220. This
difference is your maximum heart rate per minute. Your heart
simply will not beat faster than this maximum (220 - age).
When exercising to strengthen your heart, you should keep your
heart rate between 65% and 85% of your heart’s maximum rate.
"""
input(prompt)
age = int(input("Enter your age: "))
heart_rate_max = 220 - age
normal_rate1 = heart_rate_max * 0.65
normal_rate2 = heart_rate_max * 0.85
print(f"When you exercise to strengthen your heart, you should keep your heart rate between {normal_rate1:.0f} and {normal_rate2:.0f} beats per minute.")