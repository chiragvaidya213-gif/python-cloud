# from flask import Flask  # iska matlb hai ek flask se dusre flask mai import kiya hai
# data=Flask(__name__)
# @data.route('/')  # jaise ham google pe .com likhte hai vaise yaha .route likhte hai
# def demo():
#     return "this is home page"  # isse ye sentence browser pr likh kr aayega 
# if __name__=="__main__":
#     data.run()


from flask import Flask,render_template
from database import db_get_connection
data=Flask(__name__)
@data.route('/')
def homepage():
    return "hello this is home page"
@data.route('/about')
def about():
    return render_template('about.html')
@data.route('/home')
def home():
    return render_template('index.html')
if __name__=="__main__": 
    data.run() 