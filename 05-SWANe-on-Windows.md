SWANe can't run on Windows due the fact some mandatory (such as FSL) and optional but recommended dependencies (such as FreeSurfer) does not have a compatible version with the Microsoft OS.

However, starting from Windows 10 (Build 19041) it is possible to use the Windows Subsystem for Linux (WSL) feature to run a Linux environment without the need for a separate virtual machine or dual booting.

⚠Warning

Installing a Linux Distro via WSL is quite simple, but its configuration can be a bit tricky due the fact a large number of packages and dependencies usually pre-installed in a standard Linux Distro are missing and need to be installed manually.

This guide will attempt to describe the basic steps to setup the WSL environment and run SWANe properly.

 ![Shape180](RackMultipart20231204-1-abwxnz_html_ba9875587741bc38.gif)

⚠Warning

Keep in mind that, although WSL is a powerful and well-optimized tool and it is theoretically lighter in terms of resources used compared to a virtual machine, it is still a subsystem, and therefore less performing compared to a standalone Ubuntu.

This inevitably leads to a slowdown of SWANe and to an increment of memory and RAM usage by the analyses, which some less performing PCs could not handle.

 ![Shape181](RackMultipart20231204-1-abwxnz_html_b1c18914e3b849d1.gif)

## Linux Installation via Windows WSL

To install and use a Linux Environment read the [official guide](https://learn.microsoft.com/en-us/windows/wsl/install).

ⓘInfo

WSL exists in two versions.

We recommend you to use WSL2, which ensures better performance.

 ![Shape182](RackMultipart20231204-1-abwxnz_html_b4e2ecaec3f382ee.gif)

⚠Warning

As described in the **Getting Started** chapter, SWANe is developed and optimized for Ubuntu \> 20.XX.

For this reason we recommend you to install one of the suggested Ubuntu Distros on the WSL environment.

 ![Shape183](RackMultipart20231204-1-abwxnz_html_994c0827626cbad8.gif)

After the installation, the Linux Environment can be reached via the Windows File Manager.

![](RackMultipart20231204-1-abwxnz_html_c997f6047b1729a2.png)

**Fig. 17 - Linux Environment in Windows File Manager**

The environment terminal can be found in the Windows Start menu.

![](RackMultipart20231204-1-abwxnz_html_90aafd9dd331604b.png)

**Fig. 18 - Linux Environment terminal in Windows Start Menu**

To ease the Linux Environment setup, we suggest you to update both WSL and system package tool, respectively from the Windows Power Shell and the Linux terminal.

$ wsl --update

 ![Shape184](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

$ sudo apt update

 ![Shape185](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

## libGL Installation

As said in a previous warning, the Linux Distro installed via WSL lacks many libraries and dependencies usually pre-installed in a standard Distro.

**libGL** is one of them, and it's mandatory for the execution of OpenGL-based programs.

To install it on the WSL Environment execute the following command on the terminal:

$ sudo apt-get -y install python3-pyqt5

 ![Shape186](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

## dc Installation

**libGL** is a reverse-polish desk calculator, a mandatory dependency for FSL.

Such as libGL, it must probably be installed manually on a WSL Environment.

To install it, execute the following command on the terminal:

$ sudo apt-get install dc

 ![Shape187](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

## SWANe Installation

After the base configuration of the WSL Environment, SWANe can be installed and launched following the Ubuntu Installation instructions from the **Getting Started** chapter.

## WSL 2 Error: Can't open display

This error could occurs in case the WSL version used to install the Linux Environment is pre 2021.

To solve the issue, just update WSL as described at the end of the **Linux Installation via Windows WSL** paragraph.

## 3D Slicer folder permissions

The use of 3D Slicer Extension Manager for the installation of SlicerFreeSurfer could fail due the fact the 3D Slicer folder is missing the reading/writing permissions.

To solve this issue, execute the following command on the terminal:

$ sudo chmod 777 {Slicer-Folder-Name}

 ![Shape188](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)