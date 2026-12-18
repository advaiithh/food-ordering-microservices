import sys
from pathlib import Path
# Lets "python <service>/app.py" find service_factory.py in the project root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from service_factory import create_service_app
app=create_service_app("payments","Payment Service",5006,['order_id', 'amount', 'method'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5006,debug=False)
