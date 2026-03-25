from playwright.sync_api import Playwright

orders_payload = {
    "orders": [
        {
            "country": "India",
            "productOrderedId": "6960eac0c941646b7a8b3e68"
        }
    ]
}

user_details={
    "userEmail": "fazil@gmail.com",
    "userPassword": "Fazil@123"
}

class APIUtils:
    def get_token(self, playwright:Playwright):
        api_req_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_req_context.post(url="/api/ecom/auth/login",
                                        data=user_details,
                                        )
        assert response.ok
        return response.json()["token"]

    def create_order(self, playwright:Playwright):
        api_req_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        token = self.get_token(playwright)
        response = api_req_context.post(url="/api/ecom/order/create-order",
                                        data=orders_payload,
                                        headers={
                                            "Authorization":token,
                                            "Content-Type":"application/json"
                                        })

        return response.json()