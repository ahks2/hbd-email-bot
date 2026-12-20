from datetime import*
import pandas
import random
import smtplib
###################
now = datetime.now()

birtdays_data = pandas.read_csv("birthdays.csv")
birtdays_data_dic = { row["name"]:{"email": row["email"],"month": row["month"],"day":row["day"]} for (index,row) in birtdays_data.iterrows()}

connection = smtplib.SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user="",password="")
###################
for a in birtdays_data_dic: 
    if birtdays_data_dic[a]["month"]==now.month:
        if birtdays_data_dic[a]["day"]==now.day:
            with open(f"letter_templates/letter_{random.randint(1,3)}.txt","r") as letter_template:
                letter = letter_template.read()
                name = a.title()
                new_letter = letter.replace(f"[NAME]",name)
                reciever = birtdays_data_dic[a]["email"]
                connection.sendmail(from_addr="SENDER",
                to_addrs=reciever,
                msg=f"Subject: Happy Birthday Dear {name}! \n\n{new_letter}")
                
connection.close()
