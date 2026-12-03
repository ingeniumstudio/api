
from typing import Annotated
from typing import Literal

from litestar.params import Parameter

from drawing_templates_generator.defaults import (
        MODE_DEFAULT,
        SUPPORTED_FORMATS
        )

# https://docs.litestar.dev/latest/reference/params.html#litestar.params.Parameter


param_width = Annotated[int | None,
                              Parameter(
                                  description="Width",
                                  ge=0,
                                  le=4096
                              )]


param_height = Annotated[int | None,
                              Parameter(
                                  description="Height",
                                  ge=0,
                                  le=4096
                              )]


param_spacing = Annotated[int | None,
                              Parameter(
                                  description="Inner spacing",
                                  ge=0,
                                  le=1024
                              )]


param_columns = Annotated[int | None,
                              Parameter(
                                  description="Columns",
                                  ge=0,
                                  le=1024
                              )]


param_page = Annotated[str | None,
                              Parameter(
                                  description="ImageMagick page",
                                  min_length=1,
                                  max_length=12
                              )]


param_dpi = Annotated[int | None,
                              Parameter(
                                  description="ImageMagick resolution for PDF",
                                  ge=72,
                                  le=4096
                              )]


#  param_shape = Annotated[Literal[*MODE_DEFAULT.keys()] | None,
#                                Parameter(
#                                    description=f"Mode (Shape). Valid values "
#                                                f"are: {MODE_DEFAULT.keys()}",
#                                )]
param_shape = Annotated[str | None,
                              Parameter(
                                  description=f"Mode (Shape). Valid values "
                                              f"are: {MODE_DEFAULT.keys()}",
                              )]


param_dont_interlace = Annotated[bool | None,
                          Parameter(
                              description="Don't interlace",
                          )]


#  param_file_format = Annotated[Literal[*SUPPORTED_FORMATS] | None,
#                                Parameter(
#                                    description=f"File format. Valid values "
#                                                f"are: {SUPPORTED_FORMATS}",
#                                )]
param_file_format = Annotated[str | None,
                              Parameter(
                                  description=f"File format. Valid values "
                                              f"are: {SUPPORTED_FORMATS}",
                              )]


param_stroke_width = Annotated[float | None,
                              Parameter(
                                  description="Stroke width",
                                  ge=0,
                                  le=1024
                              )]


param_stroke_color = Annotated[str | None,
                               Parameter(
                                   description="Stroke color",
                                   min_length=0,
                                   max_length=32
                               )]


param_fill_color = Annotated[str | None,
                               Parameter(
                                   description="Fill color",
                                   min_length=0,
                                   max_length=32
                               )]


param_optional_background_color = Annotated[str | None,
                                       Parameter(
                                           description="Background color",
                                           min_length=0,
                                           max_length=32
                                       )]


param_equidistant = Annotated[bool | None,
                          Parameter(
                              description="Circles' origins have the same "
                                          "distance between each other",
                          )]


param_number_of_dots = Annotated[int | None,
                              Parameter(
                                  description="[`dots` only] Number of dots",
                                  ge=0,
                                  le=1024
                              )]


param_filename = Annotated[str | None,
                               Parameter(
                                   description="File name",
                                   min_length=0,
                                   max_length=32
                               )]


param_footer = Annotated[bool | None,
                          Parameter(
                              description="Show footer *(currently "
                                          "unimplemented)*."
                          )]


param_dont_center = Annotated[bool | None,
                          Parameter(
                              description="Don't center the content vertically"
                          )]


param_json_output = Annotated[bool | None,
                          Parameter(
                              description="Whether output metadata as json"
                          )]



