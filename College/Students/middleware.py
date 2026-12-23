class SimpleLoggingMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
    
    def __call__(self,request):
        print("before view:Request received")
        response = self.get_response(request)
        print("after view:Response sent")
        return response