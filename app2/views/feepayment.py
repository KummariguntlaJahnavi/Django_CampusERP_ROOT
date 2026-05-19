from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


from app2.models.feepayment_model import FeePayment
from app2.serializers.feepayment import (CreateFeePaymentSerializer, GetFeePaymentSerializer,UpdateFeePaymentSerializer )


@api_view(['GET'])
def get_feepayments(request):
    payments = FeePayment.objects.all()

    serializer = GetFeePaymentSerializer(payments,many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_feepayment(request,id): 
    try:
        payment = FeePayment.objects.get(id=id)
    except FeePayment.DoesNotExist:
        return Response({"error":"FeePayment Not Found"}, status = 404)
    
    serializer = GetFeePaymentSerializer(payment)
    return Response(serializer.data)

@api_view(['POST'])
def create_feepayment(request):
    serializer = CreateFeePaymentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)


@api_view(['PATCH'])
def update_feepayment(request,id):
    
    try:
        payment = FeePayment.object.get(id=id)
    except FeePayment.DoesNotExist:
        return Response({"error":"Course Not Found"}, status = 404)    
    
    serializer = UpdateFeePaymentSerializer(payment,data=request.data, patial=True)


    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors,status=400)

@api_view(['DELETE'])
def delete_feepayment(request):
    try:
        payment = FeePayment.object.get(id=id)
    except FeePayment.DoesNotExist:
        return Response({"error":"Course Not Found"},status = 404)


    payment.delete()
    return Response({"msg":"Deleted successfully"}, status =202)







