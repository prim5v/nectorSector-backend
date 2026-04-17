from backend.controllers.insertcontrollers import insertOrder, insertMpesaSession
import uuid
import logging
from backend.modules.mpesaPayments.stkpush_module import trigger_mpesa_stk

logger = logging.getLogger(__name__)


def addOrder(data):
    try:
        products = data.get("products")
        user_id = data.get("user_id")
        total_price = data.get("total_price")
        delivery_address = data.get("delivery_address")
        payment_method = data.get("PaymentMethod")
        status = data.get("status")

        if not products or not user_id or total_price is None or not delivery_address:
            return {"error": "Missing required fields"}, 400

        order_id = uuid.uuid4().hex[:8].upper()

        # 🔒 system controls status, not client
        # status = "pending"

        # ✅ insert order first (pending)
        insertOrder(user_id, order_id, products, total_price, delivery_address)

        # 💳 HANDLE PAYMENT
        if payment_method == "mpesa1":
            mpesa_code = data.get("mpesa_code")

            if not mpesa_code:
                return {"error": "Mpesa code required"}, 400

            insertMpesaSession(
                mpesa_code,
                total_price,
                order_id,
                user_id,
                "CustomerPayBillOnline"
            )

        elif payment_method == "mpesa2":
            mpesa_phone = data.get("mpesa_phone")

            if not mpesa_phone:
                return {"error": "Mpesa phone required"}, 400

            data = {
                "phone": mpesa_phone,
                "amount": total_price,
                "user_id": user_id,
                "order_id": order_id,
                "TransactionType": "CustomerPayBillOnline"
            }

            trigger_mpesa_stk(data)

        else:
            return {"error": "Invalid payment method"}, 400

        return {
            "message": "Order created",
            "order_id": order_id,
            "status": status
        }, 200

    except Exception as e:
        logger.exception("Order creation error")
        return {"error": "Internal server error"}, 500