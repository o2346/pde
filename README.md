# PDE

Personalized system configration for local development machine(s). It's optimized for my personal use rather than nobody else.  

<table border="0" cellspacing="0" cellpadding="0">
<tr>
<th colspan="2" bgcolor="#D0CDCD" align="center"><big>Provision Development Environment</big></th>
</tr>
<tr>
<th bgcolor="#D0CDCD" align="left" nowrap>Purpose</td>
<td bgcolor="#FFFFFF" valign="top">Personalized Provisioning of Unix-like machine</td>
</tr>
<tr>
<th bgcolor="#D0CDCD" align="left" nowrap>Operating system</td>
<td bgcolor="#FFFFFF" valign="top"><a href="https://www.debian.org/">Debian based distro</a></td>
</tr>
<tr>
<th bgcolor="#D0CDCD" align="left" nowrap>Version</td>
<td bgcolor="#FFFFFF" valign="top">3.0.0</td>
</tr>
<tr>
<th bgcolor="#D0CDCD" align="left" nowrap>Written in</td>
<td bgcolor="#FFFFFF" valign="top">Shellscript, <a href="http://docs.ansible.com/ansible/index.html">Ansible</a></td>
</tr>
</table>

Configuration code like [Server provisioning](https://en.wikipedia.org/wiki/Provisioning#Server_provisioning)

* ./provision
  * entry point
* debian/install.yml
  * Install packages(apt or other way), configure settings

## Usase

1. Install supported Operating System
1. Run command shown below  **[WARNING]** _This might cause of Destruction of your environment since it will run administratively. Use sandbox machine such as disposable VM_

```
curl https://raw.githubusercontent.com/o2346/pde/master/provision | bash -s
```

### [Optional] Provision with playbook on the develop branch instead of master

```
curl https://raw.githubusercontent.com/o2346/pde/develop/provision | bash -s - -d
```

### others

* brother printer DCP-J137N
* https://workshop-of-aruku-web.blogspot.com/2016/06/linux-mint-173.html
* https://support.brother.co.jp/j/b/downloadlist.aspx?c=jp&lang=ja&prod=dcpj137n&os=128
* https://support.brother.co.jp/j/b/downloadhowto.aspx?c=jp&lang=ja&prod=dcpj137n&os=128&dlid=dlf100889_000&flang=1001&type3=10373

```
cd /tmp
wget https://download.brother.com/welcome/dlf100889/linux-brjprinter-installer-2.2.1-1.gz
gunzip linux-brjprinter-installer-2.2.1-1.gz
sudo bash ./linux-brjprinter-installer-2.2.1-1 DCP-J132
```

### /etc/fstab

configure if necessary

## misc

* [printer](http://support.brother.co.jp/j/b/downloadhowto.aspx?c=jp&lang=ja&prod=dcpj137n&os=128&dlid=dlf100517_000&flang=1001&type3=561)
  * .deb packages

