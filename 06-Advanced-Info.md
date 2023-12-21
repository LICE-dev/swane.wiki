# SWANe main config file

All **SWANe** application preferences are stored in a .SWANe hidden text file contained in the $HOME directory.

If a conflict occurs during the SWANe execution, the User can refresh the application to the default status by deleting this file. SWANe will create a new .SWANe text file with the default preferences at the next start.

Moreover, you can manually change each preference (**at your own risk**).

![SWANe Config File](https://github.com/LICE-dev/swane/assets/65612564/ffa503fa-30ed-4b8d-ad1b-63a28f8fba72)

***

# The patient folder tree

At the creation of a new patient, **SWANe** sets up its folder tree inside the software main working directory.

The patient folder tree contains the results of the analyses launched on the patient DICOM files and a wide variety of information that can be useful for whom wants to better understand the SWANe functionalities.

Each patient folder contains a hidden .config text file. This file stores all the analyses options set via the Workflow Preferences window.

Deleting this file will reset all the patient options to default.

![SWANe Patient Folder](https://github.com/LICE-dev/swane/assets/65612564/0314a218-3d27-4eb5-aa09-aa44a4ce4bb4)

***

# The DICOM folder

The **DICOM folder** is the storage of the DICOM files added to the patient in the **Data Load subtab**.

This folder contains a subfolder for each type of analysis that can be done with **SWANe**.

![SWANe DICOM Folder](https://github.com/LICE-dev/swane/assets/65612564/af78cc85-1f94-4a69-b7d1-cb600c796cf4)

***

# The Graph folder

The **Graph folder** contains the images of the analysis algorithms launched on the patient.

![SWANe Graph Folder](https://github.com/LICE-dev/swane/assets/65612564/6c383e4b-1bb0-4d21-bcf2-c4f284149f61)

***

# The Log folder

The **Log folder** contains the log of the analysis done on the patient and their crash reports.

> [!TIP]
It is good practice to attach the log file and the crash reports to any bug reports to allow **SWANe** developers to understand the issue you are encountering.

![SWANe Log Folder](https://github.com/LICE-dev/swane/assets/65612564/f1004f7d-2c48-46c5-bff5-51d6c10edb28)

***

# The Nipype folder

The **Nipype folder** is the storage of the commands and the algorithm operations of each analysis.

![SWANe Nipype Folder](https://github.com/LICE-dev/swane/assets/65612564/e685ff21-ff80-4ada-94be-10a357b973df)

> [!TIP]
For those who want to have details of the operations of SWANe and the external libraries used (FSL, FreeSurfer, etc.), it is possible to read the full command launched by SWANe reading the file command.txt

![SWANe Command File](https://github.com/LICE-dev/swane/assets/65612564/e86ebdeb-55b6-4bfb-bd30-0d32a8155aeb)

***

# The Results folder

The **Results folder** is the storage of the outputs of all the completed **SWANe** analyses for the patient.

This folder stores also the 3D Slicer scene file, if exported.

Deleting this folder will disable the **Results subtab** for the referred patient.

![SWANe Results Folder](https://github.com/LICE-dev/swane/assets/65612564/bc6f89b4-2dbf-4fdd-8ae5-06dff3dad3de)