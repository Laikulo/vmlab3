Name:           lab-repos
Version:        10.0
Release:        3%{?dist}
Summary:        Repository definitions for the lab VM

BuildArch: 	noarch

License:        TBD
URL:            foobar.invalid
Source1:        lab-rocky.repo
Source2:        lab-epel.repo
Source3:        lab-local.repo
Source4:        RPM-GPG-KEY-LABMIN

Requires: rocky-gpg-keys
Provides: system-repos
Provides: rocky-repos(10)

%description


%prep
cp "$RPM_SOURCE_DIR"/lab-epel.repo .
cp "$RPM_SOURCE_DIR"/lab-rocky.repo .
cp "$RPM_SOURCE_DIR"/lab-local.repo .
cp "$RPM_SOURCE_DIR"/RPM-GPG-KEY-LABMIN .

%build


%install
mkdir -p %{buildroot}/etc/yum.repos.d
install lab-rocky.repo %{buildroot}/etc/yum.repos.d/lab-rocky.repo
install lab-epel.repo %{buildroot}/etc/yum.repos.d/lab-epel.repo
install lab-local.repo %{buildroot}/etc/yum.repos.d/lab-local.repo
mkdir -p %{buildroot}/etc/pki/rpm-gpg
install RPM-GPG-KEY-LABMIN %{buildroot}/etc/pki/rpm-gpg

%files
/etc/yum.repos.d/lab-rocky.repo
/etc/yum.repos.d/lab-epel.repo
/etc/yum.repos.d/lab-local.repo
/etc/pki/rpm-gpg/RPM-GPG-KEY-LABMIN


%changelog
* Wed Nov 26 2025 Super User
- 
