# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Complex error function library
Summary(pl.UTF-8):	Biblioteka zespolonej funkcji błędu
Name:		libcerf
Version:	3.9
Release:	1
License:	MIT
Group:		Libraries
#Source0Download: https://jugit.fz-juelich.de/mlz/libcerf/-/tags
Source0:	https://jugit.fz-juelich.de/mlz/libcerf/-/archive/v%{version}/%{name}-v%{version}.tar.gz
# Source0-md5:	9c8470d249754b34880ff02781f8ed98
URL:		https://jugit.fz-juelich.de/mlz/libcerf
BuildRequires:	cmake >= 3.23
BuildRequires:	gcc >= 6:4.7
BuildRequires:	gcc-c++ >= 6:11
BuildRequires:	libstdc++-devel >= 6:11
BuildRequires:	sed >= 4.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Complex error function library.

%description -l pl.UTF-8
Biblioteka zespolonej funkcji błędu.

%package devel
Summary:	Header files for libcerf library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libcerf
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files for libcerf library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libcerf.

%prep
%setup -q -n cerf-v%{version}-78082a7801dae8175d95157cfd212b4f8fa327b0

%build
%cmake -B build

%{__make} -C build

%if %{with tests}
ctest --test-dir build --output-on-failure
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

# fix broken pkg-config file
cp -p $RPM_BUILD_ROOT%{_pkgconfigdir}/libcerf{,cpp}.pc
%{__sed} -i -e '/^Name: libcerfcpp/,$ d' $RPM_BUILD_ROOT%{_pkgconfigdir}/libcerf.pc
%{__sed} -i -e '/^Name: libcerf$/,/^$/ d' $RPM_BUILD_ROOT%{_pkgconfigdir}/libcerfcpp.pc

# HTML version of man pages
%{__rm} -r $RPM_BUILD_ROOT%{_docdir}/html

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc CHANGELOG LICENSE README.md
%{_libdir}/libcerf.so.*.*
%ghost %{_libdir}/libcerf.so.3
%{_libdir}/libcerfcpp.so.*.*
%ghost %{_libdir}/libcerfcpp.so.3

%files devel
%defattr(644,root,root,755)
%{_libdir}/libcerf.so
%{_libdir}/libcerfcpp.so
%{_includedir}/cerf.h
%{_pkgconfigdir}/libcerf.pc
%{_pkgconfigdir}/libcerfcpp.pc
%{_libdir}/cmake/cerf
%{_mandir}/man3/cdawson.3*
%{_mandir}/man3/cerf.3*
%{_mandir}/man3/cerfc.3*
%{_mandir}/man3/cerfcx.3*
%{_mandir}/man3/cerfi.3*
%{_mandir}/man3/dawson.3*
%{_mandir}/man3/erfcx.3*
%{_mandir}/man3/erfi.3*
%{_mandir}/man3/im_w_of_z.3*
%{_mandir}/man3/voigt.3*
%{_mandir}/man3/voigt_hwhm.3*
%{_mandir}/man3/w_of_z.3*
