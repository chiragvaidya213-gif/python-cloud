from datetime import datetime
now=datetime.now()
print("current date:",now.time())
print("current time:",now.strftime("%I:%M:%S:%p"))
print("day :",now.strftime("%A"))          