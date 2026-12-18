import sys
from pathlib import Path
# Lets "python <service>/app.py" find service_factory.py in the project root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from service_factory import create_service_app
app=create_service_app("deliveries","Delivery Service",5008,['order_id', 'partner_name'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5008,debug=False)
