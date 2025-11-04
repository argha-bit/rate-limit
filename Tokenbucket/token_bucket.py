import time


class TokenBucket:

    def __init__(self, tokens, time_unit, accept, reject):
        self.tokens = tokens
        self.time_unit = time_unit
        self.accept = accept
        self.reject = reject
        self.bucket = tokens
        self.last_check = time.time()

    def rate_limit(self, packet):
        current = time.time()
        time_passed = current - self.last_check
        self.last_check = current

        # we will calculate number of tokens that can be added now since the last request has been processed
        self.bucket = self.bucket + time_passed * (self.tokens / self.time_unit) 

        #we simply adjust here saying in case a long time has been passed so that we do not add tokens more than bocket capacity
        if (self.bucket > self.tokens):
            self.bucket = self.tokens
        #If there are no tokens to serve the request Reject it
        if (self.bucket < 1):
            self.reject(packet)
        # If tokens are there in the bucket then reduce token and accept request.
        else:
            self.bucket = self.bucket - 1
            self.accept(packet)


def accept_request(packet):
    print("Packet Forwarded: " + str(packet))


def reject_request(packet):
    print("Packet Dropped: " + str(packet))


token_bucket = TokenBucket(10, 1, accept_request, reject_request)

packet = 0

while True:
    time.sleep(0.05) #we are providing 50 millisecond pause between two requests
    token_bucket.rate_limit(packet)
    packet += 1
    if packet == 51:
        break
