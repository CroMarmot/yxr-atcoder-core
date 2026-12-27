from typing import List, Optional

from bs4 import BeautifulSoup, Tag
from pydantic import BaseModel

from ac_core.constant import SITE_URL
from ac_core.interfaces.HttpUtil import HttpUtilInterface


class LanguageKV(BaseModel):
  value: Optional[str]
  text: Optional[str]


def fetch_language(http_util: HttpUtilInterface) -> List[LanguageKV]:
  """Fetch language key and values, need to have logged into atcoder. You can use :py:func:`ac_core.auth.fetch_login()` for login.

    :param http_util: e.g. ``requests.session()``

    :examples:

    .. code-block::

        import requests
        from ac_core.auth import fetch_login, is_logged_in
        from ac_core.language import fetch_language
        h = requests.session()
        fetch_login(h, 'username', 'password')
        assert(is_logged_in(h))
        print(fetch_language(h))
  """
  url = SITE_URL + '/contests/practice/submit'
  resp = http_util.get(url)
  assert resp.status_code == 200
  soup = BeautifulSoup(resp.text, 'lxml')
  result: List[LanguageKV] = []
  tag = soup.find('div', attrs={'id': 'select-lang-practice_1'}).find('select')
  if isinstance(tag, Tag):
    options = tag.find_all('option')
    for child in options:
      result.append(LanguageKV(value=child.get('value'), text=child.string))
  return result


# TODO get language list
# TODO add test
