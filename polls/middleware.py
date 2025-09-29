class GetClientIPMiddleware:
    """Attach request.client_ip for convnience """
    def __init__(self,get_response):
        self.get_response=get_response

    def __call__(self,request):
        ip=request.META.get('HTTP_X_FORWARDED_FOR')
        if ip:
            ip=ip.split(',')[0].strip()
        else:
            ip=request.META.get('REMOTE_ADDR')
            request.client_ip=ip
            return self.get_response(request)
