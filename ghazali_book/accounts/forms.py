from django import forms


class PhoneLoginForm(forms.Form):

    phone = forms.CharField(
        max_length=15,
        min_length=11,
        label="شماره موبایل",
        widget=forms.TextInput(
            attrs={
                "placeholder": "09123456789",
                "class": "form-control",
                "dir": "ltr",
            }
        ),
    )

    def clean_phone(self):
        phone = self.cleaned_data["phone"]

        phone = phone.strip()

        if not phone.isdigit():
            raise forms.ValidationError(
                "شماره موبایل باید فقط شامل اعداد باشد."
            )

        if not phone.startswith("09") or len(phone) != 11:
            raise forms.ValidationError(
                "شماره موبایل معتبر وارد کنید."
            )

        return phone

class OTPVerificationForm(forms.Form):

    code = forms.CharField(
        max_length=6,
        min_length=6,
        label="کد تأیید",
        widget=forms.TextInput(
            attrs={
                "placeholder": "123456",
                "class": "form-control",
                "dir": "ltr",
                "autocomplete": "one-time-code",
            }
        ),
    )

    def clean_code(self):
        code = self.cleaned_data["code"]

        if not code.isdigit():
            raise forms.ValidationError(
                "کد تأیید باید فقط شامل اعداد باشد."
            )

        return code