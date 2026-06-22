import joblib
import pandas as pd

# Load model
model = joblib.load("../models/ids_model.pkl")

# Load encoders
protocol_encoder = joblib.load("../models/protocol_encoder.pkl")
service_encoder = joblib.load("../models/service_encoder.pkl")
flag_encoder = joblib.load("../models/flag_encoder.pkl")

print("AI Enhanced IDS Started")
print("-" * 40)

while True:

    protocol = input("Protocol (tcp/udp/icmp): ")
    service = input("Service (http/private/ftp_data): ")
    flag = input("Flag (SF/S0/REJ): ")

    protocol = protocol_encoder.transform([protocol])[0]
    service = service_encoder.transform([service])[0]
    flag = flag_encoder.transform([flag])[0]

    sample = {
        "duration":0,
        "protocol_type":protocol,
        "service":service,
        "flag":flag,
        "src_bytes":491,
        "dst_bytes":0,
        "land":0,
        "wrong_fragment":0,
        "urgent":0,
        "hot":0,
        "num_failed_logins":0,
        "logged_in":1,
        "num_compromised":0,
        "root_shell":0,
        "su_attempted":0,
        "num_root":0,
        "num_file_creations":0,
        "num_shells":0,
        "num_access_files":0,
        "num_outbound_cmds":0,
        "is_host_login":0,
        "is_guest_login":0,
        "count":2,
        "srv_count":2,
        "serror_rate":0,
        "srv_serror_rate":0,
        "rerror_rate":0,
        "srv_rerror_rate":0,
        "same_srv_rate":1,
        "diff_srv_rate":0,
        "srv_diff_host_rate":0,
        "dst_host_count":150,
        "dst_host_srv_count":25,
        "dst_host_same_srv_rate":0.17,
        "dst_host_diff_srv_rate":0.03,
        "dst_host_same_src_port_rate":0.17,
        "dst_host_srv_diff_host_rate":0,
        "dst_host_serror_rate":0,
        "dst_host_srv_serror_rate":0,
        "dst_host_rerror_rate":0.05,
        "dst_host_srv_rerror_rate":0,
        "difficulty":20
    }

    X = pd.DataFrame([sample])

    prediction = model.predict(X)

    print("\nPrediction:", prediction[0])

    if prediction[0] == 11:
        print("NORMAL TRAFFIC")
    else:
        print("INTRUSION DETECTED")

    print("-"*40)