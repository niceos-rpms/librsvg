%bcond_without check

%global cairo_version 1.18.0

Name:           librsvg
Version:        2.61.0
Release:        1%{?dist}
Summary:        An SVG library based on cairo
Summary(ru):    SVG-библиотека на базе cairo

# RU: librsvg сама по себе LGPL-2.1-or-later; лицензии зависимостей Rust-crate см. LICENSE.dependencies.
# EN: librsvg itself is LGPL-2.1-or-later; Rust crate dependency licenses are listed in LICENSE.dependencies.
License:        LGPL-2.1-or-later AND Apache-2.0 AND BSD-3-Clause AND MIT AND MPL-2.0 AND Unicode-DFS-2016 AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR MIT) AND (MIT OR Apache-2.0 OR Zlib) AND (Unlicense OR MIT)
URL:            https://wiki.gnome.org/Projects/LibRsvg
Source0:        https://download.gnome.org/sources/librsvg/2.61/librsvg-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cargo
BuildRequires:  cargo-c >= 0.9.19
BuildRequires:  gcc
BuildRequires:  meson >= 1.2.0
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  rust

BuildRequires:  gi-docgen
BuildRequires:  vala
BuildRequires:  /usr/bin/rst2man

BuildRequires:  pkgconfig(cairo) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-gobject) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-png) >= %{cairo_version}
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pangoft2)

Requires:       cairo%{?_isa} >= %{cairo_version}
Requires:       cairo-gobject%{?_isa} >= %{cairo_version}

# Obsoletes:      rsvg-pixbuf-loader < %{version}-%{release}
Provides:       librsvg2 = %{version}-%{release}

%description
librsvg is a library for rendering SVG images, using cairo as the rendering
backend.

%description -l ru
librsvg — библиотека для рендеринга SVG-изображений с использованием cairo.

%package        devel
Summary:        Libraries and headers for librsvg
Summary(ru):    Библиотеки и заголовки для librsvg
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       librsvg2-devel = %{version}-%{release}

%description -n %{name}-devel
This package provides the necessary development libraries and include files to
allow you to develop with librsvg.

%description -l ru -n %{name}-devel
Пакет содержит файлы разработки (заголовки и библиотеки), необходимые для
создания программ, использующих librsvg.

%package        tools
Summary:        Extra tools for librsvg
Summary(ru):    Дополнительные утилиты librsvg
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       librsvg2-tools = %{version}-%{release}

%description -n %{name}-tools
This package provides extra utilities based on the librsvg library.

%description -l ru -n %{name}-tools
Пакет содержит дополнительные утилиты, основанные на библиотеке librsvg.

%prep
%autosetup -p1 -n librsvg-%{version}
sed -e "/OUTDIR/s|,| / 'librsvg-2.61.0', '--no-namespace-dir',|" \
    -e '/output/s|Rsvg-2.0|librsvg-2.61.0|'                      \
    -i doc/meson.build

%build
%meson %{nil}
%meson_build

%install
%meson_install

# RU: Не полезно в этом пакете.
# EN: Not useful for this package.
rm -f %{buildroot}%{_pkgdocdir}/COMPILING.md

%if %{with check}
%check
%meson_test
%endif

%ldconfig_scriptlets

%files
%doc code-of-conduct.md NEWS README.md
%license COPYING.LIB
%{_libdir}/librsvg-2.so.*
%dir %{_libdir}/girepository-1.0
%{_libdir}/girepository-1.0/Rsvg-2.0.typelib
%{_datadir}/thumbnailers/librsvg.thumbnailer
%{_libdir}/gdk-pixbuf-2.0/2.10.0/loaders/libpixbufloader_svg.so

%files devel
%{_libdir}/librsvg-2.so
%{_includedir}/librsvg-2.0/
%{_libdir}/pkgconfig/librsvg-2.0.pc
%dir %{_datadir}/gir-1.0
%{_datadir}/gir-1.0/Rsvg-2.0.gir
%dir %{_datadir}/vala
%dir %{_datadir}/vala/vapi
%{_datadir}/vala/vapi/librsvg-2.0.vapi
%{_datadir}/vala/vapi/librsvg-2.0.deps
%{_docdir}/librsvg-%{version}/*

%files tools
%{_bindir}/rsvg-convert
%{_mandir}/man1/rsvg-convert.1*

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.61.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
