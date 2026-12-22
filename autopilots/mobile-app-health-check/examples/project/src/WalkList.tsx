import React from 'react';
import { ScrollView, Text, TouchableOpacity, View } from 'react-native';

type Walk = { id: string; name: string; km: number };

export function WalkList({ walks, onDelete }: { walks: Walk[]; onDelete: (id: string) => void }) {
  return (
    <ScrollView>
      {walks.map((walk) => (
        <View key={walk.id} style={{ flexDirection: 'row' }}>
          <Text style={{ fontSize: 11 }} allowFontScaling={false}>{walk.name}</Text>
          <TouchableOpacity style={{ width: 24, height: 24 }} onPress={() => onDelete(walk.id)}>
            <Text>x</Text>
          </TouchableOpacity>
        </View>
      ))}
    </ScrollView>
  );
}
