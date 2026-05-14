from transbank.webpay.webpay_plus.transaction import Transaction
from transbank.common.options import WebpayOptions
from transbank.common.integration_type import IntegrationType
from transbank.common.integration_api_keys import IntegrationApiKeys


commerce_code = "597055555532"

api_key = IntegrationApiKeys.WEBPAY

tx = Transaction(
    WebpayOptions(
        commerce_code,
        api_key,
        IntegrationType.TEST
    )
)