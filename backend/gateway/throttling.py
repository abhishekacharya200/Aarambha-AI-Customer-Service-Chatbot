from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class ChatAnonThrottle(AnonRateThrottle):
    rate = '20/min'


class ChatUserThrottle(UserRateThrottle):
    rate = '60/min'
