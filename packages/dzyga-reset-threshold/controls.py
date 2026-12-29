"""Two intentional proof failures. Neither changes the saved certificate."""
import contextlib
import io
import verify
from tracks import Atlas


def expect_rejection(atlas, reason, location):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            verify.check(atlas)
    except RuntimeError as exc:
        if not str(exc).startswith(location+' uncovered input'):
            raise
        print('EXPECTED REJECTION',reason,str(exc))
    else:
        raise ValueError('A broken proposal passed: '+reason)


if __name__=='__main__':
    atlas=Atlas().build()
    original=verify.rules['I']
    try:
        verify.rules['I']=[('U','1')]
        expect_rejection(atlas,'drop K0 at first fork','I')
    finally:
        verify.rules['I']=original
    original=verify.correct
    def only_aaaa(k,off,c):
        if c=='b':
            return '('+original(k,off,c)+') and not (j=p-1 and ('+off+')+t=4p-3)'
        return original(k,off,c)
    try:
        verify.correct=only_aaaa
        expect_rejection(atlas,'forbid abba on a tight path','V')
    finally:
        verify.correct=original
