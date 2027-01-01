
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from departments.models import Department
from .models import StaffUser


class StaffUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=False,
        style={'input_type': 'password'}
    )

    class Meta:
        model = StaffUser
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'role',
            'department',
            'is_active',
            'password',
        ]
        read_only_fields = ['id']

    def validate_password(self, value):
        validate_password(value, user=self.instance)
        return value

    def validate(self, attrs):
        role = attrs.get(
            'role',
            self.instance.role if self.instance else None
        )

        department = attrs.get(
            'department',
            self.instance.department if self.instance else None
        )

        if role == StaffUser.Role.DEPARTMENT and not department:
            raise serializers.ValidationError({
                'department': 'Department personnel must belong to a department.'
            })

        if department and not department.is_active:
            raise serializers.ValidationError({
                'department': 'Select an active department.'
            })

        if not self.instance and not attrs.get('password'):
            raise serializers.ValidationError({
                'password': 'A password is required when creating an account.'
            })

        return attrs

    def create(self, validated_data):
        password = validated_data.pop('password')
        return StaffUser.objects.create_user(
            password=password,
            **validated_data
        )

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)

        instance = super().update(instance, validated_data)

        if password:
            instance.set_password(password)
            instance.save(update_fields=['password'])

        return instance
