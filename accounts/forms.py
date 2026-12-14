
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


attrs = {'class': 'form-control'}


# تسجيل الدخول

class LoginForm(AuthenticationForm):

    username = forms.CharField(
        label='اسم المستخدم',
        widget=forms.TextInput(attrs=attrs)
    )

    password = forms.CharField(
        label='كلمة المرور',
        strip=False,
        widget=forms.PasswordInput(attrs=attrs)
    )


# إنشاء حساب جديد

class CreateForm(UserCreationForm):

    first_name = forms.CharField(
        label='الاسم الأول',
        widget=forms.TextInput(attrs=attrs)
    )

    last_name = forms.CharField(
        label='الاسم الأخير',
        widget=forms.TextInput(attrs=attrs)
    )

    username = forms.CharField(
        label='اسم المستخدم',
        widget=forms.TextInput(attrs=attrs)
    )

    email = forms.EmailField(
        label='البريد الإلكتروني',
        widget=forms.EmailInput(attrs=attrs)
    )

    password1 = forms.CharField(
        label='كلمة المرور',
        strip=False,
        widget=forms.PasswordInput(attrs=attrs)
    )

    password2 = forms.CharField(
        label='تأكيد كلمة المرور',
        strip=False,
        widget=forms.PasswordInput(attrs=attrs)
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2'
        )


# تعديل الملف الشخصي

class Profile(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'first_name',
            'last_name',
            'email'
        ]

        labels = {
            'first_name': 'الاسم الأول',
            'last_name': 'الاسم الأخير',
            'email': 'البريد الإلكتروني'
        }

        widgets = {
            'first_name': forms.TextInput(attrs=attrs),
            'last_name': forms.TextInput(attrs=attrs),
            'email': forms.EmailInput(attrs=attrs),
        }
