total_seconds= input("plasse type the namber of seconds : \n")
total_seconds = int(total_seconds)
total_minutes = total_seconds // 60
total_hours = total_minutes // 60
remaining_seconds = total_seconds % 60
remaining_minutes = total_minutes % 60  
print(f"{total_seconds} seconds is equal to {total_hours} hours, {remaining_minutes} minutes, and {remaining_seconds} seconds.")