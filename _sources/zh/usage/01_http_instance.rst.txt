http 实例
=========

你需要提供一个 http ``instance``，最简单的做法是直接使用 ``requests.session()`` 作为 ``instance``

自定义实例示例：

.. code-block:: 

    from ac_core.interfaces.HttpUtil import HttpUtilInterface,HttpRespInterface
    class Helper(HttpUtilInterface,HttpRespInterface):
    
        def __init__(self, session):
            self.session = session # 非必须
            self.text = '' # 必须
            self.status_code = 0 # 必须
    
        # 必须
        def get(self, url: str, allow_redirects=True) -> HttpRespInterface:
            resp = self.session.get(url=url, allow_redirects=allow_redirects)
            self.status_code = resp.status_code
            self.text = resp.text
            return self
    
        # 必须
        def post(self, url: str, data: str) -> HttpRespInterface:
            resp = self.session.post(url=url, data=data)
            self.status_code = resp.status_code
            self.text = resp.text
            return self
