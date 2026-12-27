# git windows usage info

## setup

go to [git-scm.org](https://git-scm.com/) and download/run the installer.

once installed, open git bash from your windows menu and type `git --version`

git bash is a terminal that provides git + many unix commands. every command written in any guide in this repo ought to cover
both linux and git bash usage.

you will need to run the following:

```sh
git config --global user.name "Jane Smith"
git config --global user.email "jane@example.com"
git config --global init.defaultBranch main
```

use your name and email associated with your github account. otherwise git bash will not be able to interface with github, or else
there will be an identity mismatch on github (and it won't be associated to your account...)

run this and make sure everything looks good:
```sh
git config --global --list
```

brief unix command rundown:
```sh
pwd         # shows current directory
ls          # lists current directory contents
cd <dir>    # change directory
cd ..       # go back a dir
mkdir <dir> # make a new dir

# not unix, specific to git bash
explorer .  # opens current directory in windows explorer
```

to get to your documents directory, for example:
```sh
cd /c/Users/Jane/Documents
```

imma be fr, i am not sure how github account authentication works on windows, so just clone https, not ssh (unless u know what u are doing). if more git instructions are needed ask thomas for their slide deck.
