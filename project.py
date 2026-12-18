from flask import Flask
data=Flask(__name__)
@data.route('/')
def demo():
    return "this is home page"
if __name__=="__main__":
    data.run()
