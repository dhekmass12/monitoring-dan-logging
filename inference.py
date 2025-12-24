# Kode untuk menjalankan prometheus di terminal
# sudo ./prometheus --config.file=prometheus.yml

# Kode untuk run image
# docker run --name classification -p 5005:8080 dhekmass12/classification:latest 

# request body API untuk menjalankan model klasifikasi (POST http://127.0.0.1:8000/predict)
# {
#     "dataframe_records": [
#       {
#         "Air temperature": 310,
#         "Process temperature": 320.6,
#         "Rotational speed": 1551,
#         "Torque": 70.8,
#         "Tool wear": 200
#       },
#       {
#         "Air temperature": 298,
#         "Process temperature": 320.6,
#         "Rotational speed": 1551,
#         "Torque": 40.8,
#         "Tool wear": 200
#       }
#     ]
# }

# Predictions: 0: Mesin Aman, else: Mesin ada problem
