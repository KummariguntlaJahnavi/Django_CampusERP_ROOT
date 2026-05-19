from rest_framework import serializers

from app2.models.feepayment_model import FeePayment


class CreateFeePaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeePayment
        fields = ["student","semester","amount_paid","payment_date","status"]


class GetFeePaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeePayment
        fields =  ["id","student","semester","amount_paid","payment_date","status"]


class UpdateFeePaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeePayment
        fields =  ["student","semester","amount_paid","payment_date","status"]