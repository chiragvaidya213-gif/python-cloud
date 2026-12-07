import pywhatkit
phone="+917498265052"
message="hellow how are you?"
pywhatkit.sendwhatmsg_instantly(phone_no=phone
                                ,message=message,
                                wait_time=5,
                                tab_close=True,
                                close_time=3)
print("whatsup message send")