%global real_name cuda_culibos

%global debug_package %{nil}
%global __strip /bin/true
%global _missing_build_ids_terminate_build 0
%global _build_id_links none
%global major_package_version 13-1

Name:           %(echo %real_name | tr '_' '-')-devel
Epoch:          1
Version:        13.5.76
Release:        1%{?dist}
Summary:        CUDA Culibos Math development library
License:        CUDA Toolkit
URL:            https://developer.nvidia.com/cuda-toolkit
ExclusiveArch:  x86_64 aarch64

Source0:        https://developer.download.nvidia.com/compute/cuda/redist/%{real_name}/linux-x86_64/%{real_name}-linux-x86_64-%{version}-archive.tar.xz
Source1:        https://developer.download.nvidia.com/compute/cuda/redist/%{real_name}/linux-sbsa/%{real_name}-linux-sbsa-%{version}-archive.tar.xz

Conflicts:      %{name}-%{major_package_version} < %{?epoch:%{epoch}:}%{version}-%{release}
 
%description
CUDA CULIBOS is a Math Libraries fork of the cuos library.

%prep
%ifarch x86_64
%setup -q -n %{real_name}-linux-x86_64-%{version}-archive
%endif

%ifarch aarch64
%setup -q -T -b 1 -n %{real_name}-linux-sbsa-%{version}-archive
%endif

%install
install -p -m 0755 -D lib/libculibos.a %{buildroot}%{_libdir}/libculibos.a

%files
%license LICENSE
%{_libdir}/libculibos.a

%changelog
* Fri Dec 11 2026 Simone Caronni <negativo17@gmail.com> - 1:13.5.76-1
- Update to 13.5.76.

* Sat Nov 28 2026 Simone Caronni <negativo17@gmail.com> - 1:13.5.25-1
- Update to 13.5.25.

* Tue Sep 29 2026 Simone Caronni <negativo17@gmail.com> - 1:13.4.49-1
- Update to 13.4.49.

* Wed Jul 22 2026 Simone Caronni <negativo17@gmail.com> - 1:13.3.33-1
- Update to 13.3.33.

* Thu Mar 19 2026 Simone Caronni <negativo17@gmail.com> - 1:13.2.51-1
- Update to 13.2.51.

* Mon Feb 02 2026 Simone Caronni <negativo17@gmail.com> - 1:13.1.115-1
- Update to 13.1.115.

* Sun Oct 26 2025 Simone Caronni <negativo17@gmail.com> - 1:13.0.85-1
- Update to 13.0.85.

* Wed Sep 03 2025 Simone Caronni <negativo17@gmail.com> - 1:13.0.39-1
- First build.
