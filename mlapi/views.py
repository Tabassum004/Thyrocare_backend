import os
import numpy as np
import pickle
from django.http import JsonResponse
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings

MODEL_PATH = settings.BASE_DIR / 'ml_models' / 'thyroid_BERT_model.pkl'
IMPUTER_PATH = settings.BASE_DIR / 'ml_models' / 'thyroid_BERT_imputer.pkl'

with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

with open(IMPUTER_PATH, 'rb') as f:
    imputer =pickle.load(f)

# ['age', 'TSH', 'T3', 'TT4', 'T4U', 'FTI', 'TBG']

class predict_thAPI(APIView):
    def post(self,request):
       
        tsh = request.data.get("TSH")
        t3 = request.data.get("T3")
        tt4 = request.data.get("TT4")
        
        
        try:
            
            tsh_v = float(tsh)
            t3_v = float(t3)
            tt4_v = float(tt4)
            
          
            manual_input = np.array([[tsh_v,t3_v,tt4_v]])
            input_imputed = imputer.transform(manual_input)

            prediction = model.predict(input_imputed)[0]
            probability = model.predict_proba(input_imputed)[0]
            confidence = float(max(probability))*100

            return Response({
                'prediction': 'Disease' if prediction == 1 else 'No Disease',
                'confidence': f'{confidence:.2f}%'
            })

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

