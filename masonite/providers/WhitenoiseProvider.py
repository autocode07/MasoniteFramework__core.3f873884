''' A WhiteNoiseProvider Service Provider '''
from masonite.provider import ServiceProvider
from whitenoise import WhiteNoise

class WhitenoiseProvider(ServiceProvider):
    wsgi = False

    def register(self):
        """TODO: Implement this function"""
        self.application.bind('WhiteNoise', WhiteNoise)

    def boot(self, Application):
        """ Wraps the WSGI server in a whitenoise container """
        """TODO: Implement this function"""
        if hasattr(Application, 'make_wsgi'):
            wsgi_app = Application.make_wsgi()
            Application._wsgi = WhiteNoise(wsgi_app)
        elif hasattr(Application, 'wsgi'):
            Application.wsgi = WhiteNoise(Application.wsgi)
