import type { Meta, StoryObj } from "@storybook/react";
import {
  AppIcon,
  AppIconDrawIt,
  AppIconFormIt,
  LockupDrawIt,
  LockupDrawItOnDark,
  LockupFormIt,
  LockupHorizontal,
  LockupHorizontalOnDark,
  LockupPlay,
  LockupStacked,
  LockupStackedOnDark,
  Mark,
} from "@chamuka/icons";
import { Stack } from "@chamuka/ui";

const meta: Meta = { title: "Brand/Icons" };
export default meta;

export const OnLight: StoryObj = {
  render: () => (
    <div style={{ background: "var(--paper)", padding: 32 }}>
      <Stack gap="6">
        <Stack direction="row" gap="6" align="center">
          <Mark title="Chamuka mark" height={64} width={66} />
          <AppIcon title="Chamuka icon" height={64} width={64} />
          <AppIconDrawIt title="DrawIt icon" height={64} width={64} />
          <AppIconFormIt title="FormIt icon" height={64} width={64} />
        </Stack>
        <LockupHorizontal title="Chamuka" height={48} width={234} />
        <LockupStacked title="Chamuka stacked" height={96} width={146} />
        <LockupDrawIt title="Chamuka DrawIt" height={48} width={350} />
        <LockupFormIt title="Chamuka FormIt" height={48} width={350} />
        <LockupPlay title="Chamuka Play" height={48} width={350} />
      </Stack>
    </div>
  ),
};

export const OnDark: StoryObj = {
  render: () => (
    <div style={{ background: "var(--ink)", padding: 32 }}>
      <Stack gap="6">
        <LockupHorizontalOnDark title="Chamuka" height={48} width={234} />
        <LockupStackedOnDark title="Chamuka stacked" height={96} width={146} />
        <LockupDrawItOnDark title="Chamuka DrawIt" height={48} width={350} />
      </Stack>
    </div>
  ),
};
