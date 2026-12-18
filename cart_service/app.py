import sys
from pathlib import Path
# Lets "python <service>/app.py" find service_factory.py in the project root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from service_factory import create_service_app
app=create_service_app("cart_items","Cart Service",5004,['user_id', 'menu_item_id', 'quantity'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5004,debug=False)
