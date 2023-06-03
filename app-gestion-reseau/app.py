from flask import render_template, redirect, Response, Flask, request
from controller.controller import connect, get_interfaces_list
import prometheus_client
from prometheus_client.core import CollectorRegistry
from prometheus_client import Summary, Counter, Histogram, Gauge
import time

app = Flask(__name__)

INF = float("inf")

graphs = {}
graphs['c'] = Counter('python_request_operations_total', 'The total number of processed requests')
graphs['h'] = Histogram('python_request_duration_seconds', 'Histogram for the duration in seconds.', buckets=(1, 2, 5, 6, 10, INF))

@app.route('/')
def redirect_to_index():
    return redirect('/index', code=302)

@app.route('/index', methods=['POST', 'GET'])
def index():
    if request.method == 'POST':
        result = request.form.to_dict()
        device = connect('cisco_ios', result['hostname'], result['username'], result['password'], result['port'])
        return render_template('index.html', result=get_interfaces_list(device))
    else:
        return render_template('index.html')

@app.route('/my-route')  # Add the route decorator for my_route
def my_route():
    start = time.time()
    graphs['c'].inc()
    time.sleep(0.600)
    end = time.time()
    graphs['h'].observe(end - start)

    # No explicit return statement

@app.route("/metrics")
def requests_count():
    res = []
    for k, v in graphs.items():
        res.append(prometheus_client.generate_latest(v))
    return Response(res, mimetype="text/plain")

@app.errorhandler(500)
def connection_time_out(e):
    return render_template('500.html'), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)
