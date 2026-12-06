pkgname = "mupdf"
pkgver = "1.28.7"
pkgrel = 0
build_wrksrc = f"{pkgname}-{pkgver}-source"
build_style = "makefile"
make_cmd = "make"
make_build_args = [
    "shared=yes",
    "tofu=yes",
    "tofu_cjk=yes",
    "build=release",
    "USE_SYSTEM_LIBS=yes",
    "USE_SYSTEM_GLUT=no",
    "USE_CMARK_GFM=no",
    "verbose=yes",
]
make_install_args = [
    "prefix=/usr",
    "install",
    "install-shared-c",
    "install-extra-apps",
]
hostmakedepends = [
    "desktop-file-utils",
    "pkgconf",
]
makedepends = [
    "brotli-devel",
    "freetype-devel",
    "gumbo-parser-devel",
    "harfbuzz-devel",
    "jbig2dec-devel",
    "libjpeg-turbo-devel",
    "libx11-devel",
    "libxext-devel",
    "libxrandr-devel",
    "mesa-devel",
    "openjpeg-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Lightweight PDF and XPS viewer"
license = "AGPL-3.0-or-later"
url = "https://mupdf.com"
source = f"https://mupdf.com/downloads/archive/{pkgname}-{pkgver}-source.tar.gz"
sha256 = "4052527c5064dc15033f8c2d842665afd409be520c9f52945ef703e5dec9d3ea"
# Upstream Makefile has no test target; parallel build is fragile
options = ["!parallel", "!check"]


def pre_build(self):
    # Generate mupdf.pc from template (upstream does not ship one)
    self.log(f"generating mupdf.pc")
    pc = (self.cwd / "mupdf.pc.in").read_text()
    pc = pc.replace("@@VERSION@@", self.pkgver)
    (self.cwd / "mupdf.pc").write_text(pc)


def post_install(self):
    self.install_license("COPYING")
    # Install pkg-config file
    self.install_file("mupdf.pc", "usr/lib/pkgconfig")


@subpackage("mupdf-devel")
def _(self):
    return self.default_devel(extra=[
        "usr/lib/pkgconfig/mupdf.pc",
        "usr/lib/*.a",
    ])


@subpackage("mupdf-libs")
def _(self):
    self.subdesc = "Lightweight PDF and XPS viewer (libraries)"
    return []


@subpackage("mupdf-x11")
def _(self):
    self.subdesc = "Lightweight PDF and XPS viewer (X11 backend)"
    self.depends = [self.parent]
    return [
        "usr/bin/mupdf-x11",
        "usr/bin/mupdf-x11-curl",
    ]


@subpackage("mupdf-gl")
def _(self):
    self.subdesc = "Lightweight PDF and XPS viewer (OpenGL backend)"
    self.depends = [self.parent]
    return ["usr/bin/mupdf-gl"]


@subpackage("mupdf-tools")
def _(self):
    self.subdesc = "Tools for a lightweight PDF and XPS viewer"
    self.depends = [self.parent]
    return [
        "usr/bin/mutool",
        "usr/bin/muraster",
    ]
