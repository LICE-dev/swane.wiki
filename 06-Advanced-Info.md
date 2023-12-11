# SWANe main config file

All **SWANe** application preferences are stored in a .SWANe hidden text file contained in the $HOME directory.

If a conflict occurs during the SWANe execution, the User can refresh the application to the default status by deleting this file. SWANe will create a new .SWANe text file with the default preferences at the next start.

Moreover, you can manually change each preference (**at your own risk**).

***

# The patient folder tree

At the creation of a new patient, **SWANe** sets up its folder tree inside the software main directory.

The patient folder tree contains the results of the analyses launched on the patient DICOM files and a wide variety of information that can be useful for whom wants to better understand the SWANe functionalities.

Each patient folder contains a hidden .config text file. This file stores all the analyses options set via the Workflow Preferences window.

Deleting this file will reset all the patient options to default.

***

# The DICOM folder

The **DICOM folder** is the storage of the DICOM files added to the patient in the **Data Load subtab**.

This folder contains a subfolder for each type of analysis that can be done with **SWANe**.

***

# The Graph folder

The **Graph folder** contains the images of the analysis algorithms launched on the patient.

***

# The Log folder

The **Log folder** contains log of the analysis done on the patient.

> [!TIP]
It is good practice to attach this log file to any bug reports to allow SWANe develoeprs to understand the issue you are encountering.

***

# The Nipype folder

The **Nipype folder** is the storage of the commands and the algorithm operations of each analysis.

> [!TIP]
For those who want to have details of the operations of SWANe and the external libraries used (FSL, FreeSurfer, etc.), it is possible to read the full command launched by SWANe reading the file command.txt

> **$command.txt**
> bet ref.nii.gz ref\_brain.nii.gz –f 0.50 –m –R -t

***

# The Scene folder

The **Scene folder** is the storage of the outputs of all the completed **SWANe** analyses for the patient.

This folder stores also the 3D Slicer scene file, if exported.

Deleting this folder will disable the **Results subtab** for the referred patient.