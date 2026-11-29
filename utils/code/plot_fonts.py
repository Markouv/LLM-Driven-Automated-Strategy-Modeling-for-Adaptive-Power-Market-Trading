"""Find figure fonts on any platform without distributing proprietary fonts."""
import os
from pathlib import Path
import warnings


def paper_font_family():
    from matplotlib import font_manager

    directory = os.environ.get('PAPER_FONT_DIR')
    if directory:
        for path in Path(directory).glob('*'):
            if path.suffix.lower() in ('.ttf', '.otf', '.ttc'):
                font_manager.fontManager.addfont(path)
    for family in ('Times New Roman', 'Liberation Serif', 'DejaVu Serif'):
        try:
            font_manager.findfont(font_manager.FontProperties(family=family),
                                  fallback_to_default=False)
        except ValueError:
            continue
        if family != 'Times New Roman':
            warnings.warn(f'Using {family}; install Times New Roman or set PAPER_FONT_DIR '
                          'to reproduce the original figure typography.', stacklevel=2)
        return family
    raise RuntimeError('No serif font is available to Matplotlib.')
