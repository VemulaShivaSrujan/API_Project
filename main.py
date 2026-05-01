import requests

BASE_URL = "https://reqres.in/api"
API_KEY = "free_user_3D81z7kxE2k9F5Nmg4ELfoKAJDu"


# ---------------- LOGIN ----------------
def login():
    url = f"{BASE_URL}/login"

    payload = {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    }

    headers = {
        "x-api-key": API_KEY
    }

    response = requests.post(url, json=payload, headers=headers)

    print("Login Status:", response.status_code)

    if response.status_code == 200:
        return response.json().get("token")
    return None


# ---------------- GET USER ----------------
def get_user():
    headers = {
        "x-api-key": API_KEY
    }

    response = requests.get(f"{BASE_URL}/users/2", headers=headers)
    data = response.json()

    print("User Data:", data)
    return data


# ---------------- UPDATE USER ----------------
def update_user():
    headers = {
        "x-api-key": API_KEY
    }

    payload = {
        "name": "Srujan",
        "job": "QA Engineer"
    }

    response = requests.put(f"{BASE_URL}/users/2", headers=headers, json=payload)
    data = response.json()

    print("Update Response:", data)
    return data


# ---------------- GENERIC VALIDATOR ----------------
def validate_response(response, required_keys):
    for key in required_keys:
        if key not in response:
            print(f"❌ Missing key: {key}")
            return False

        if response[key] is None:
            print(f"❌ Null value: {key}")
            return False

    print("✅ Response Valid")
    return True


# ---------------- USER VALIDATION ----------------
def validate_user(user_response):
    if "data" not in user_response:
        print("❌ Invalid User Response")
        return False

    required_keys = ["id", "email", "first_name"]
    return validate_response(user_response["data"], required_keys)


# ---------------- MAIN FUNCTION ----------------
def main():
    print("---- STEP 1: LOGIN ----")
    login()

    print("\n---- STEP 2: GET USER ----")
    user = get_user()

    print("\n---- STEP 3: VALIDATE USER ----")
    validate_user(user)

    print("\n---- STEP 4: UPDATE USER ----")
    update_res = update_user()

    print("\n---- STEP 5: VALIDATE UPDATE ----")
    validate_response(update_res, ["name", "job", "updatedAt"])


if __name__ == "__main__":
    main()