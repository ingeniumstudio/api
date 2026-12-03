from typing import Annotated
from typing import Literal

from litestar.params import Parameter

# https://docs.litestar.dev/latest/reference/params.html#litestar.params.Parameter
param_optional_text = Annotated[str | None,
                                    Parameter(
                                        description="Input text",
                                        min_length=0,
                                        max_length=8192
                                    )]

param_required_text = Annotated[str,
                                    Parameter(
                                        description="Input text",
                                        min_length=0,
                                        max_length=8192
                                    )]

param_padding = Annotated[int,
                              Parameter(
                                  description="Inner padding",
                                  ge=0,
                                  le=1024
                              )]


param_width = Annotated[int,
                              Parameter(
                                  description="Width",
                                  ge=0,
                                  le=4096
                              )]

param_height = Annotated[int,
                              Parameter(
                                  description="Height",
                                  ge=0,
                                  le=4096
                              )]

param_spacing = Annotated[int,
                              Parameter(
                                  description="Inner spacing",
                                  ge=0,
                                  le=1024
                              )]

param_columns = Annotated[int,
                              Parameter(
                                  description="Columns",
                                  ge=0,
                                  le=1024
                              )]

param_page = Annotated[str,
                              Parameter(
                                  description="ImageMagick page",
                                  min_length=1,
                                  max_length=12
                              )]

param_dpi = Annotated[int,
                              Parameter(
                                  description="ImageMagick resolution for PDF",
                                  ge=72,
                                  le=4096
                              )]

param_shape = Annotated[str,
                              Parameter(
                                  description="Shape",
                                  min_length=0,
                                  max_length=22
                              )]

param_dont_interlace = Annotated[bool,
                          Parameter(
                              description="Don't interlace",
                          )]


param_file_format = Annotated[str,
                              Parameter(
                                  description="File format ('png' or 'pdf')",
                                  min_length=0,
                                  max_length=12
                              )]

param_stroke_width = Annotated[int,
                              Parameter(
                                  description="Stroke width",
                                  ge=0,
                                  le=1024
                              )]

param_stroke_color = Annotated[str,
                               Parameter(
                                   description="Stroke color",
                                   min_length=0,
                                   max_length=32
                               )]

param_fill_color = Annotated[str,
                               Parameter(
                                   description="Fill color",
                                   min_length=0,
                                   max_length=32
                               )]

param_equidistant = Annotated[bool,
                          Parameter(
                              description="Circles' origins have the same "
                                          "distance between each other",
                          )]

param_number_of_dots = Annotated[int,
                              Parameter(
                                  description="Number of dots",
                                  ge=0,
                                  le=1024
                              )]


param_filename = Annotated[str,
                               Parameter(
                                   description="File name",
                                   min_length=0,
                                   max_length=32
                               )]

param_footer = Annotated[bool,
                          Parameter(
                              description="Show footer"
                          )]

param_dont_center = Annotated[bool,
                          Parameter(
                              description="Don't center the content vertically"
                          )]


param_json_output = Annotated[bool,
                          Parameter(
                              description="Wether output metadata as json"
                          )]

param_space_padding = Annotated[bool,
                          Parameter(
                              description="Makes all lines the same lenght by adding spaces after text",
                          )]

#  param_foreground_color = Annotated[str | None,
param_foreground_color = Annotated[str,
                                       Parameter(
                                           description="**Foreground color**",
                                           min_length=0,
                                           max_length=32
                                       )]

#  param_background_color = Annotated[str | None,
param_background_color = Annotated[str,
                                       Parameter(
                                           description="Background color",
                                           min_length=0,
                                           max_length=32
                                       )]

param_font_size = Annotated[int,
                                Parameter(
                                    description="Font size",
                                    ge=5,
                                    le=288
                                )]

param_box = Annotated[bool,
                          Parameter(
                              description="Bounding box",
                          )]

cowsay_sample = """

```
 _______
< hello >
 -------
        \\   ^__^
         \\  (oo)\\_______
            (__)\\       )\\/\\
                ||----w |
                ||     ||
```
"""

param_description_cowsay = """
Cowsay input `text`
"""


param_cowsay = Annotated[bool,
                             Parameter(
                                 description=param_description_cowsay,
                             )]

param_fortune = Annotated[bool,
                              Parameter(
                                  description="Show random fortune; input "
                                              "`text` is ignored if `true`",
                              )]

param_dhammapada_number = Annotated[int | None,
                                        Parameter(
                                            description="Dhammapada "
                                                        "verse number",
                                            ge=1,
                                            le=423
                                        )]

dhammapada_formats = Literal["txt", "png"]

param_dhammapada_format = Annotated[dhammapada_formats | None,
                                        Parameter(
                                            description="Output format; `png`"
                                                        " for `image/png` or"
                                                        " empty for"
                                                        " `text/plain`",
                                        )]

param_dhammapada_show_time = Annotated[bool,
                              Parameter(
                                  description="Whether show the time the verse"
                                              "was drawn"
                              )]
