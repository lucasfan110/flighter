from data.database import get_user_id_from_session, get_user_from_session_token


# def test_get_user_id_from_session():
#     user_id = get_user_id_from_session(
#         "018d4c79825c2448ebd1a57c29e647071189b43155a3297b18abcf29f2c76bf0"
#     )
#
#     assert user_id == 1


def test_get_user_from_session():
    user = get_user_from_session_token(
        "018d4c79825c2448ebd1a57c29e647071189b43155a3297b18abcf29f2c76bf0"
    )

    print(user)

    assert user is not None
